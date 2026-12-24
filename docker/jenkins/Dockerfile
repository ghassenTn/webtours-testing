# Jenkins pour exécuter la suite de tests Web Tours.
# L'image officielle ne contient ni Python ni les plugins de pipeline :
# on ajoute python3 (pour pytest) et les plugins workflow/junit/git.
FROM jenkins/jenkins:lts-jdk21

USER root
RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 python3-venv python3-pip curl git \
 && rm -rf /var/lib/apt/lists/*

RUN jenkins-plugin-cli --plugins workflow-aggregator junit git ws-cleanup timestamper

USER jenkins
