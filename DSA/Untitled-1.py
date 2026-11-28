'''
Q3. Event Registration System
Difficulty: Medium
Concepts: Classes, dictionaries, sets, removing elements, state management
'''

class Event:
    def __init__(self, capacity):
        self.capacity = capacity
        self.registered = []
        self.waitlist = []
    def register(self, name):
        if name in self.registered:
            return "duplicate"
        elif self.capacity >0:
            self.registered.append(name)
            self.capacity -=1
            return "registered"
        else:
            self.waitlist.append(name)
            return "waitlisted"
    def cancel(self, name):
        if name in self.registered:
            self.registered.remove(name)
            self.registered.append(self.waitlist[0])
            self.waitlist.pop(0)
            return True
        elif name in self.waitlist:
            self.waitlist.remove(name)
            return True
        else:
            return False
    def get_attendees(self):
        return sorted(self.registered, key=str.lower)
    def get_waitlist(self):
        copy_waitlist = self.waitlist
        return copy_waitlist

event = Event(2)

assert event.register("Maya") == "registered"
assert event.register("Leo") == "registered"
assert event.register("Sam") == "waitlisted"
assert event.register("Anna") == "waitlisted"
assert event.register("Maya") == "duplicate"

assert event.get_attendees() == ["Leo", "Maya"]
assert event.get_waitlist() == ["Sam", "Anna"]

assert event.cancel("Leo") is True

assert event.get_attendees() == ["Maya", "Sam"]
assert event.get_waitlist() == ["Anna"]

assert event.cancel("Anna") is True
assert event.get_waitlist() == []

assert event.cancel("Unknown") is False