pipeline {
    agent any
    options {
        timestamps()
        disableConcurrentBuilds()
    }
    stages {
        stage('Install') {
            steps {
                sh 'python -m pip install --no-cache-dir -r requirements-dev.txt'
            }
        }
        stage('Test') {
            steps {
                sh 'python -m pytest -q'
            }
        }
        stage('Trivy filesystem scan') {
            steps {
                sh '''
                    docker run --rm \
                      -v "$WORKSPACE:/work" \
                      aquasec/trivy:0.59.1 \
                      fs --scanners vuln,secret,misconfig \
                      --severity HIGH,CRITICAL --exit-code 1 /work
                '''
            }
        }
        stage('SonarQube') {
            when {
                expression { return env.SONAR_HOST_URL?.trim() }
            }
            steps {
                withSonarQubeEnv('sonarqube') {
                    script {
                        def scannerHome = tool 'SonarScanner'
                        sh "${scannerHome}/bin/sonar-scanner"
                    }
                }
            }
        }
        stage('Build container') {
            steps {
                sh 'docker build -t semiconductor-devsecops:$BUILD_NUMBER .'
            }
        }
    }
    post {
        always {
            deleteDir()
        }
    }
}
