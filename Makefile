# Makefile for the backend_challenge project

.PHONY: up down logs migrate
DOCKER_COMPOSE := docker compose

up:
	$(DOCKER_COMPOSE) up --build -d

down:
	$(DOCKER_COMPOSE) down

logs:
	$(DOCKER_COMPOSE) logs -f

migrate:
	$(DOCKER_COMPOSE) exec web python manage.py migrate

test:
	$(DOCKER_COMPOSE) exec web pytest
