import requests 
import json


class The_class:
    def __init__(self, url):
      self.url = url
      
    def get_data(self):
      self.response = requests.get(self.url)
      self.json_data = self.response.json()
      self.cleaned_data = json.dumps(self.json_data, indent=4)
        
    def show_data(self):
      self.email = self.json_data.get("email")
      for item in self.json_data:
        if self.email is None:
          print(f"there is no email")
        else:
          print(self.json_data['email'])
          break
        

post_id = input("Please Enter post id -->: ")
first_request = The_class(f"https://jsonplaceholder.typicode.com/users/{post_id}")
first_request.get_data()
first_request.show_data()
print(first_request)
