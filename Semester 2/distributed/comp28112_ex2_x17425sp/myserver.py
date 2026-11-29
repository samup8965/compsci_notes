from ex2utils import Server
import sys

class myserver(Server):
    
    def onStart(self):
        self.count = 0
        self.users = {}
        self.printOutput("Server started")
        
    def onConnect(self, socket):
        self.count += 1
        self.printOutput("new client connected")
        self.printOutput(f"{self.count} active clients")
        
    def onMessage(self, socket, message):
        parts = message.strip().split(" ", 1)
        
        command = parts[0]
        
        ### Safe for commands like online_users which dont have more parameters
        if len(parts) > 1:
            parameters = parts[1]
        else:
            parameters = ""
            
        current_username = None
        for user, user_socket in self.users.items():
            if user_socket == socket:
                current_username = user
                break
        
        if command == "register":
            username = parameters.strip()
            
            already_registered_name = None
            for name, user_socket in self.users.items():
                if user_socket == socket:
                    already_registered_name = name
                    break
            if already_registered_name:
                socket.send(f"You are already registered as {already_registered_name}\n".encode())
                return True
                
  
            if not username:
                socket.send(b"Invalid username\n")
            elif username in self.users:
                socket.send(b"username already taken\n")
            else:
                self.users[username] = socket
                socket.send(f"{username} registered\n".encode())
                self.printOutput(f"{username} registered")
            
            return True
        # Check registration for all other commands
        if current_username is None:
            socket.send(b"not registered\n")
            return True

        if command == "send_all":
            
            self.printOutput(f"[Broadcast] {current_username}: {parameters}")
            
            formatted_msg = f"message from {current_username}: {parameters}\n"
            for user_socket in self.users.values():
                user_socket.send(formatted_msg.encode())
                
        elif command == "send_one":
            if "|" not in parameters:
                socket.send(b"Usage: send_one <username> | <message>\n")
            else:
                target_user, msg_text = parameters.split("|", 1)
                target_user = target_user.strip()
                msg_text = msg_text.strip()

                if target_user in self.users:
                    formatted_msg = f"message from {current_username}: {msg_text}\n"
                    self.users[target_user].send(formatted_msg.encode())
                    self.printOutput(f"[Private] {current_username} -> {target_user}: {msg_text}")
                else:
                    socket.send(b"not registered\n")

        elif command == "online_users":
            user_list = ", ".join(self.users.keys()) + "\n"
            socket.send(user_list.encode())

        elif command == "close_connection":
            socket.send(b"Client exiting")
            return False 

        else:
            socket.send(b"unknown command\n")
        
        return True
        
    def onDisconnect(self, socket):
        self.count -= 1
        
        user_to_remove = None
        for username, user_socket in self.users.items():
            if user_socket == socket:
                user_to_remove = username
                break
        
        
        if user_to_remove:
            del self.users[user_to_remove]
            self.printOutput(f"{user_to_remove} has left the building.")
            
        self.printOutput("a client disconnected")
        self.printOutput(f"{self.count} active clients")
    

# Parse the IP address and port you wish to listen on.
ip = sys.argv[1]
port = int(sys.argv[2])

# Create an echo server.
server = myserver()

# If you want to be an egomaniac, comment out the above command, and uncomment the
# one below...
# server = EgoServer()

# Start server
server.start(ip, port)