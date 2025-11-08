class emp:
    eid:int
    name:str
    sal:float
    def __init__(self,eid,name,sal):
        self.eid=eid
        self.name=name
        self.sal=sal
    def __str__(self):
        return str(self.eid) +'  '+ self.name +'  '+ str(self.sal)
e1=emp(101,'ajay',25000)
e2=emp(102,'neha',50000)
e3=emp(103,'yash',30000)
e4=emp(104,'moni',35000)
e=[e1,e2,e3,e4]