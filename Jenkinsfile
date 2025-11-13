pipeline {
    // Agente 'any' usa o executor disponível (no seu caso, o contêiner Jenkins rodando no Docker/WSL)
    agent any 

    // Variável para nomear a imagem Docker que será construída
    environment {
        DOCKER_IMAGE = "planner-test-image:${BUILD_ID}"
    }

    stages {
        stage('Checkout') {
            steps {
                // 1. Clona o repositório. Este passo é automático quando
                // você configura "Pipeline script from SCM" no Jenkins.
                echo "Código do projeto obtido do SCM."
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Construindo imagem Docker para testes..."
                // 2. Constrói a imagem Docker usando o Dockerfile na raiz.
                // Usa o BUILD_ID do Jenkins para criar uma tag única.
                script {
                    sh "docker build -t ${DOCKER_IMAGE} ."
                }
            }
        }

        stage('Run Unit Tests & Coverage') {
            steps {
                echo "Executando testes com Pytest e Cobertura..."
                // 3. Executa a imagem. O CMD no Dockerfile roda: pytest --cov=study
                script {
                    sh "docker run --rm ${DOCKER_IMAGE}"
                }
                echo "Testes concluídos. Resultados no log."
            }
        }

        // Você pode adicionar mais estágios aqui, como "Deploy", "Clean Up", etc.
    }
}