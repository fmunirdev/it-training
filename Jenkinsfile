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
                sh "python3 -m pip install -r requirements-dev.txt"
                sh "python3 -m pytest"
            }
        }
    }
}
