from rest_framework.request import Request

from .models import Variable, VariableGroup, Organization

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticated

# VariableGroup.DoesNotExist

class CreateVariablesAPIView(APIView):
    authentication_classes = [SessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]
    # serializer_class = VariableSerializer

    def post(self, request: Request, organization_id: int) -> Response:

        # serializer: VariableSerializar = self.get_serializer()
        # serializer.is_valid()
        data = request.data

        result = {"data": []}

        for item in data:
            name = item["name"]
            formula = item["formula"]
            description = item["description"]
            group_name = item["variable_group_name"]

            try:
                group = VariableGroup.objects.get(name=group_name)

                var = Variable(
                    name=name,
                    formula=formula,
                    description=description,
                    variable_group=group
                )
                var.save()

                item_result = {}
                item_result["id"] = var.id
                item_result["name"] = name
                item_result["formula"] = formula
                item_result["description"] = description
                item_result["variable_group"] = {"id": group.id, "name": group.name}

                result["data"].append(item_result)
            except VariableGroup.DoesNotExist:
                raise Exception()
        # update_calculations() follow-up for whiteboard exercise, ignore for now

        return Response(result)
