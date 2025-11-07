from axiomelectrus import Electrus

client: Electrus = Electrus()
databse = client["ReportAutomation"]

userscollection = databse["UsersCollection"]
uploadscollection = databse["UploadsCollection"]
