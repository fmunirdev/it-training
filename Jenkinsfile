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
    }
}
