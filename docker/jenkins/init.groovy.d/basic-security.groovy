// Crée un compte admin local au premier démarrage (aucun assistant de
// configuration). Identifiants définis par variables d'environnement
// JENKINS_ADMIN_ID / JENKINS_ADMIN_PASSWORD (défauts pour usage local uniquement).
import jenkins.model.Jenkins
import hudson.security.HudsonPrivateSecurityRealm
import hudson.security.FullControlOnceLoggedInAuthorizationStrategy

def jenkins = Jenkins.instance
def id = System.getenv("JENKINS_ADMIN_ID") ?: "admin"
def pwd = System.getenv("JENKINS_ADMIN_PASSWORD") ?: "admin123"

def realm = new HudsonPrivateSecurityRealm(false)
realm.createAccount(id, pwd)
jenkins.setSecurityRealm(realm)

def strategy = new FullControlOnceLoggedInAuthorizationStrategy()
strategy.setAllowAnonymousRead(false)
jenkins.setAuthorizationStrategy(strategy)

jenkins.save()
println "Jenkins: compte admin '${id}' créé."
