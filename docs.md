# Commands:
Get Username From ID: `{"cmd":"getuser","uid":"user-id"}`\
Success: `{"cmd":"success","value":"username"}`\
Failure: `{"cmd": "error","value":"This user ID doesn't exist."}` - User ID doesn't exist on the server\
\
Send Message (Server broadcasts this to all users): `{"cmd":"send","channel":"general","uid":"user-id","content":"Hello world!"}`\
Success: `{"cmd":"send","channel":"general","uid":"user-id","content":"Hello world!"}`\
Error 1: `{"cmd": "error","value":"This user ID doesn't exist."}` - User ID doesn't exist on the server\
Error 2: `{"cmd": "error","value":"Missing key information like channel/id/content."}` - Missing at least one important part of the packet.\
\
Login to Account: `{"cmd":"login","username":"demousername","password":"demopassword"}`\
Success: `{"cmd":"success","value":"userid"}`\
Error: `{"cmd": "error","value":"Improper login: username and password combination is incorrect."}` - Invalid login, password and/or username is incorrect.\
\
Register Account: `{"cmd":"register","username":"demousername","password":"demopassword"}`\
Success: `{"cmd":"success","value":userid}`
Error 1: `{"cmd": "error","value":"Missing username or password. 4 char password minimum."}` - Password is missing, username is missing, password is less than 4 chars long.\
Error 2: `{"cmd": "error","value":"User already registered under this name."}` - User is already registered under username.