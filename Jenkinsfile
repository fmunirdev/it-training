pipeline {
    agent any

    stages {

        stage("Test") {
            steps {
                sh "python3 -m pip install -r requirements-dev.txt"
                sh "python3 -m pytest"
            }
        }
    }
}
