from graphviz import Digraph
class Value:
    def __init__(self,data,_children=(),_op=''):#Setting the internal variables for the Value class
        self.data=data #Stores the data
        self._prev=set(_children)#Stores the numbers that gave the data in a set so it would be easy to check
        self._op=_op #Stores the operator
    def __repr__(self):
        return f"Value(data={self.data})"#Gives the very beautiful display of the classe Value(data=...)
    def __add__(self,other):
        out=Value(self.data+other.data)#Introduces addition to the class a+b -> a.__add__(b)
        return out
    def __mul__(self,other):
        out=Value(self.data*other.data)#Introduces multiplication to the class a*b-> a.__mul__(b)
        return out
    def __truediv__(self, other):
        out=Value(self.data/other.data)#Introduces true division to the class a*b-> a.__mul__(b)
        return out
    def __floordiv__(self, other):
        out=Value(self.data//other.data)#Introduces soft division to the class a*b-> a.__mul__(b)
        return out
    def __pow__(self, other):
        out=Value(self.data**other.data)#Introduces power to the class a*b-> a.__pow__(b)
        return out
    

    

a=Value(2.0)
b=Value(3.0)
c=Value(5.0)
h=Value(0.00001)

dy1da=a*b+c/h
a+=h
dy2da=a*b+c/h
print(f'y1:{dy1da}')
print(f'y2:{dy2da}')