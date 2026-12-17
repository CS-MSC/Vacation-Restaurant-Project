class restaurant():
    def __init__(self, name, rating, notes, location, date):
        self.name = name
        self.rating = rating
        self.notes = notes
        self.location = location
        self.date = date
    
    def add_Name(self,input):
        self.name = input 

    def add_Rating(self, input):
        self.rating = input


    def add_notes(self, input):
        if input != None:
            self.notes = input

    def add_location(self,input):
        self.location = input

    def summary(self):
        formatted_notes = "\n".join(self.notes) if self.notes else "None"
        return f"Restaurant: {self.name} | Date: {self.date} | Rating: {self.rating}/5 | {(self.location).summary()} | \nNotes: {formatted_notes} "

class snack():
    def __init__(self, name, rating, notes, location, date):
        self.name = name
        self.rating = rating
        self.notes = notes
        self.location = location
        self.date = date
    
    def add_Name(self,input):
        self.name = input 

    def add_Rating(self, input):
        self.rating = input

    def add_notes(self, input):
        if input != None:
            self.notes = input

    def add_location(self,input):
        self.location = input

    def add_date(self, input):
        self.date = input

    def summary(self):
        formatted_notes = "\n".join(self.notes) if self.notes else "None"
        return f"Snack Name: {self.name} | Date: {self.date} | Rating: {self.rating}/5 | {(self.location).summary()} | \nNotes: \n{formatted_notes} "

class location():
    def __init__(self, location_name, coordinates=""):
        self.location_name = location_name
        self.coordinates = coordinates
    def add_name(self, name):
        self.location_name = name

    def add_coordinates(self, input):
        self.coordinates = input

    def summary(self):
        if self.coordinates == "":
            return f"Location: {self.location_name}"
        else:
            return f"Location: {self.location_name}, Coordinates: {self.coordinates}"