pipeline {
    agent any

    stages {
        stage("Test") {
            agent {
                docker {
                    image "python:3.12-slim"
                }
            }
            steps {
                sh "python3 -m venv .venv"
                sh ".venv/bin/python -m pip install -r requirements-dev.txt"
                sh ".venv/bin/python -m pytest --junitxml=pytest-results.xml"
            }
            post {
                always {
                    junit "pytest-results.xml"
                    archiveArtifacts artifacts: "pytest-results.xml", allowEmptyArchive: true
                }
            }
        }

        stage("Build and Push Docker Image") {
            steps {
                script {
                    def imageTag = sh(
                        script: "git rev-parse HEAD",
                        returnStdout: true
                    ).trim().take(7)
                    withEnv(["IMAGE_TAG=${imageTag}"]) {
                        withCredentials([usernamePassword(
                            credentialsId: "dh-flask-app-creds-id",
                            usernameVariable: "DOCKERHUB_USERNAME",
                            passwordVariable: "DOCKERHUB_PASSWORD"
                        )]) {
                            sh '''
                                set +x
                                set -eu
                                printf '%s' "$DOCKERHUB_PASSWORD" | docker login --username "$DOCKERHUB_USERNAME" --password-stdin
                                trap 'docker logout' EXIT
                                docker build --tag "fmunirdev/flask-app:$IMAGE_TAG" --tag "fmunirdev/flask-app:latest" .
                                docker push "fmunirdev/flask-app:$IMAGE_TAG"
                                docker push "fmunirdev/flask-app:latest"
                            '''
                        }
                    }
                }
            }
        }
    }
}
