pipeline {
  agent any

  environment {
    IMAGE_NAME = 'devsecops-pipeline-lab'
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Install') {
      steps {
        sh 'python3 -m venv .venv'
        sh '. .venv/bin/activate && pip install --upgrade pip && pip install -e ".[dev]"'
      }
    }

    stage('Quality') {
      steps {
        sh '. .venv/bin/activate && ruff check .'
        sh '. .venv/bin/activate && mypy src'
        sh '. .venv/bin/activate && pytest'
      }
    }

    stage('Security') {
      steps {
        sh '. .venv/bin/activate && bandit -r src'
        sh '. .venv/bin/activate && pip-audit'
      }
    }

    stage('Build Container') {
      steps {
        sh 'docker build -t ${IMAGE_NAME}:jenkins .'
      }
    }
  }
}
