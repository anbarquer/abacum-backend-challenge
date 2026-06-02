import pytest
from rest_framework.test import APIClient
from rest_framework import status
from users.models import User
from variables.models import VariableGroup, Variable, Organization


@pytest.fixture
def test_data():
    organization_a = Organization.objects.create(name="Organization A")
    user_a = User.objects.create_user(
        username='user_a',
        email='user_a@example.com',
        password='password123'
    )
    organization_a.users.add(user_a)

    organization_b = Organization.objects.create(name="Organization B")
    user_b = User.objects.create_user(
        username='user_b',
        email='user_b@example.com',
        password='password123'
    )
    organization_b.users.add(user_b)

    variable_group_a1 = VariableGroup(
        name='Group A1',
        organization=organization_a,
    )
    variable_group_a1.save()

    variable_group_a2 = VariableGroup(
        name='Group A2',
        organization=organization_a,
    )
    variable_group_a2.save()

    variable_group_b1 = VariableGroup(
        name='Group B1',
        organization=organization_b,
    )
    variable_group_b1.save()

    # Create variables for each Group (3 variables per Group)
    # Variables for Group A1
    variables_a1 = []
    for i in range(1, 4):
        var = Variable(
            name=f'Variable A1-{i}',
            formula=f'x + {i}',
            description=f'Test variable {i} for group A1',
            variable_group=variable_group_a1
        )
        var.save()
        variables_a1.append(var)

    # Variables for group A2
    variables_a2 = []
    for i in range(4, 7):
        var = Variable(
            name=f'Variable A2-{i}',
            formula=f'y * {i}',
            description=f'Test variable {i} for Group A2',
            variable_group=variable_group_a2
        )
        var.save()
        variables_a2.append(var)

    # Variables for group B1
    variables_b1 = []
    for i in range(7, 10):
        var = Variable(
            name=f'Variable B1-{i}',
            formula=f'z - {i}',
            description=f'Test variable {i} for Group B1',
            variable_group=variable_group_b1
        )
        var.save()
        variables_b1.append(var)

    return {
        "organizations": {
            'organization_a': organization_a,
            'organization_b': organization_b,
        },
        'users': {
            'user_a': user_a,
            'user_b': user_b
        },
        'variable_groups': {
            'group_a1': variable_group_a1,
            'group_a2': variable_group_a2,
            'group_b1': variable_group_b1
        },
        'variables': {
            'group_a1_vars': variables_a1,
            'group_a2_vars': variables_a2,
            'group_b1_vars': variables_b1
        }
    }


@pytest.mark.django_db
def test_create_variables_returns_success(test_data):
    client = APIClient()
    user = test_data['users']['user_a']
    organization_a = test_data['organizations']['organization_a']
    client.force_authenticate(user=user)

    url = f"/api/v1/organization/{organization_a.id}/variables/"
    request_data = [
        {
            "name": "My new variable",
            "formula": "X + 3",
            "description": "Bla bla",
            "variable_group_name": "Group A1"
        },
        {
            "name": "My new variable 2",
            "formula": "Bla + Y",
            "description": "different Bla bla",
            "variable_group_name": "Group B1"
        },
    ]
    response = client.post(url, data=request_data, content_type='application/json')

    assert response.status_code == status.HTTP_200_OK

    response_data = response.json()["data"]
    assert len(response_data) == 2
