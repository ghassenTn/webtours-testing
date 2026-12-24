pipeline {
    agent any

    parameters {
        string(name: 'BASE_URL', defaultValue: 'http://webtours:1080',
               description: 'URL de l\'application Web Tours testée')
    }

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    environment {
        WT_BASE_URL = "${params.BASE_URL}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Préparer l\'environnement') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -q -U pip
                    .venv/bin/pip install -q -r requirements.txt
                    .venv/bin/python -m pytest --version
                '''
            }
        }

        stage('Vérifier l\'application') {
            steps {
                sh 'curl -fsS "$WT_BASE_URL/WebTours/index.htm" | grep -i "Web Tours"'
            }
        }

        stage('Exécuter la suite FT / ET / BT / PT') {
            steps {
                // Les tests qui documentent un bug connu sont en xfail :
                // le build reste vert, le rapport JUnit montre les XFAIL.
                sh '.venv/bin/python -m pytest tests -v --junitxml=reports/junit.xml'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
        }
        cleanup {
            cleanWs(deleteDirs: true, notFailBuild: true)
        }
    }
}
