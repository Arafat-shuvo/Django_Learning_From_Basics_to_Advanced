# Capstone: Task Manager REST API

Build a task management API that brings together Django models, authentication, serializers, permissions, and automated tests.

## Suggested data model

- **Project**: name, description, owner, created timestamp.
- **Task**: project, title, description, status, due date, created timestamp.
- **Membership** (optional): project, user, role.

## Required features

1. Authenticated users can create projects.
2. Project owners can invite or manage members.
3. Users can create, read, update, and delete tasks within projects they can access.
4. Task lists support status filtering, search, ordering, and pagination.
5. API responses use serializers and meaningful HTTP status codes.
6. Automated tests cover permissions and invalid input.

## Suggested milestones

- Create models and migrations.
- Add serializers and validation.
- Build API views or viewsets and URL routing.
- Add authentication and object-level permission checks.
- Add filtering, pagination, and tests.
- Document endpoints with example requests and responses.

## Definition of done

A user cannot access another user's private project or tasks. All core endpoints have tests, and setup instructions allow a new developer to run the project locally.