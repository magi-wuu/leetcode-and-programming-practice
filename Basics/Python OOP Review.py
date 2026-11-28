#Q1 dictionary aggregation
dict = {}
def aggregate(lst):
    for el,quantity in lst:
        dict[el] = dict.get(el, 0) + quantity
    return list(dict.items())
donations = [
    {"item": "books", "quantity": 5},
    {"item": "books", "quantity": 3}
]

#dictionary aggregation with dict not list
def alt(lst):
    for entry in lst:
        dict[entry["item"]] = dict.get(entry["item"],0)+entry["quantity"]
    return list(dict.items())

print(alt(donations))

#Q2 greedy algorithm
def min_req(reqs, need):
    count = 0
    reqs = sorted(reqs,reverse=True)
    while need > 0:
        need -= reqs[0]
        reqs.pop(0)
        count += 1 
    return count

requests = [5, 6, 2, 7]
need = 15

def min_req2(reqs, need):
    reqs = sorted(reqs,reverse=True)
    for count, req in enumerate(reqs, start=1):
        if need > 0:
            need -= req
            if need == 0:
                return count
        else:
            return count-1
    return -1
    

print(min_req2([5, 6, 2, 7], 20))

#Q3

class SupplyManager:
    def __init__(self):
        self.inventory ={}
        self.backlog =[]
    def fufill_requests(self):
        self.backlog.sort()
        while self.backlog != []: 
            pending_req = self.backlog[0]
            if self.inventory.get(pending_req[1],-1) >= pending_req[2]:
                self.inventory[pending_req[1]] -= pending_req[2]
                self.backlog.pop(0)
            else:
                break
    def place_request(self, item, quantity, deadline):
        self.backlog.append((deadline, item, quantity))
        self.fufill_requests()
    def receive_donation(self, item, quantity):
        self.inventory[item] = self.inventory.get(item,0)+quantity
        self.fufill_requests()

manager = SupplyManager()

manager.place_request("books", 5, 3)
manager.place_request("books", 2, 1)
manager.receive_donation("books", 4)
print(manager.inventory)
print(manager.backlog)

#Q4
class BookManager:
    def __init__(self):
        self.amount = 0
        self.requests = []
    def mk_req(self,requestID, quantity, deadline):
        self.requests.append((deadline, requestID, quantity))
        self.fufill_requests()
    def mk_donation(self, quantity):
        self.amount += quantity
        self.fufill_requests()
    def pending_requests(self):
        return (x[0] for x in self.requests)
    def fufill_requests(self):
        self.requests.sort()
        while self.requests[0][2] <= self.amount:
            self.amount -= self.requests[0][2]
            self.requests.pop(0)
            
#Q5
def max_shifts(shifts):
    shifts = sorted(shifts)
    shiftList = sorted(shifts, key=lambda shift: shift[1]-shift[0])
    counter = 0 
    if shiftList:
        for i in range(len(shiftList)):
            if i == len(shiftList)-1:
                return len(shiftList)
            elif shiftList[i][1]<= shiftList[i+1][0]:
                counter += 1
            else:
                return counter+1
    else:
        return 0
assert max_shifts([(9, 12), (11, 13), (8, 10), (13, 15)]) == 3
assert max_shifts([(1, 5), (2, 6), (3, 7)]) == 1
assert max_shifts([(1, 2), (2, 3), (3, 4)]) == 3
assert max_shifts([(1, 10), (2, 3), (4, 5), (6, 7)]) == 3
assert max_shifts([]) == 0









    
        
        

        
        
        
    
        


