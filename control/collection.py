import request as r
import validation as v
import json
class Collection:
    def __init__(self):
        self.array=[]

    def new_member_input(self):
        request=r.VactinationPointRequest()
        request.input()
        self.array.append(request)

    def read_from_file(self,file):
        with open(file,"r") as F:
            for line in F:
                d=json.loads(line)
                request=r.VactinationPointRequest()
                if request.data_read(d):
                    self.array.append(request)

    def print(self):
        print("\n Requests are:")
        for i in range(len(self.array)):
            print("Request ",i)
            self.array[i].print()

    def max_used_point(self):
        m=0 
        point=""
        for p in v.points:
            requests=0
            for i in self.array:
                if i.__dict__["point"]==p:
                    requests+=1
            if m<requests:
                m=requests
                point=p
        return point, m

    def write_point(self,file):
        m,p=self.max_used_point()
        with open(file,"w") as f:
            f.write(point+str(m))