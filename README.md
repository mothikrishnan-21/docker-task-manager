
# Docker Task Manager

A simple task management application built using Python Flask and SQLite, containerized using Docker and automated with GitHub Actions CI/CD.

## Features

- Add, complete, undo and delete tasks.
- SQLite database with persistent Docker volume.
- Docker bridge networking.
- Docker Compose configuration.
- Application health monitoring through `/health`.
- Automated testing using Pytest.
- Automated CI/CD pipeline using GitHub Actions.

## Technologies Used

- Python
- Flask
- SQLite
- Docker
- Docker Compose
- Docker Hub
- Git and GitHub
- GitHub Actions
- YAML
- Pytest

## Run Locally Using Docker Compose

1. Install and start Docker Desktop.
2. Open the project directory.
3. Run:

   ```bash
   docker compose up --build -d
   ```

4. Open http://localhost:5000
5. Check application health:

   http://localhost:5000/health

6. Stop the application:

   ```bash
   docker compose down
   ```

The named Docker volume `task_data` preserves the database when the container is recreated.

## Docker Hub

Docker Hub Repository:

https://hub.docker.com/r/mothikrish1810/docker-task-manager

Pull the published image:

```bash
docker pull mothikrish1810/docker-task-manager:1.0
```

Run the image:

```bash
docker run -d --name task-manager -p 5000:5000 -v task_data:/data mothikrish1810/docker-task-manager:1.0
```

## Automated Testing

This project uses Pytest to test the Flask application.

Install dependencies:

```bash
pip install -r requirements.txt
```

Run automated tests:

```bash
python -m pytest -v
```

The test suite covers:

- Homepage loading.
- Application health endpoint.
- Adding tasks.
- Deleting tasks.

## CI/CD Pipeline Using GitHub Actions

A GitHub Actions workflow automatically builds, tests and publishes the Docker image.

Workflow file:

`.github/workflows/docker-ci-cd.yml`

### Pipeline Stages

1. **Checkout Code:** Retrieves the latest repository code.
2. **Setup Python:** Configures the Python environment.
3. **Install Dependencies:** Installs application requirements.
4. **Automated Testing:** Executes Pytest test cases.
5. **Docker Build:** Builds the application Docker image.
6. **Container Testing:** Runs the container and checks its health endpoint.
7. **Docker Hub Authentication:** Logs in securely using GitHub repository secrets.
8. **Image Publishing:** Pushes the Docker image to Docker Hub.

### Workflow Triggers

- Runs on pushes to the `main` branch.
- Runs on pull requests targeting the `main` branch.
- Publishes the Docker image after successful tests on pushes to `main`.

### GitHub Secrets

The workflow uses the following repository secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

Sensitive credentials are stored securely in GitHub Actions Secrets and are not included in the source code.

## Project Repository

GitHub:

https://github.com/mothikrishnan-21/docker-task-manager

GitHub Actions Workflow:

https://github.com/mothikrishnan-21/docker-task-manager/actions

## Conclusion

This project demonstrates containerization of a Flask application using Docker and implementation of an automated CI/CD pipeline using GitHub Actions.

The pipeline automates application testing, Docker image building and publishing to Docker Hub, improving development efficiency and deployment consistency.
