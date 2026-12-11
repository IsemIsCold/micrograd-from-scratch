import os
import math
from graphviz import Digraph

os.environ["PATH"] += r";C:\Program Files\Graphviz\bin"

class Value:
    def __init__(self,data,_children=(),_op='',label='', grad=float(0) , _backward=0):#Setting the internal variables for the Value class
        self.data=data #Stores the data
        self._prev=set(_children)#Stores the numbers that gave the data in a set so it would be easy to check
        self._op=_op #Stores the operator
        self.label=label
        self.grad=grad
        self._backward= lambda: None

    def __repr__(self):
        return f"Value(data={self.data} , Childrem={self._prev} , Operator={self._op} , Label={self.label})"#Gives the very beautiful display of the classe
    
    def __add__(self,other):
        out=Value(self.data+other.data,(self,other),'+')#Introduces addition to the class a+b -> a.__add__(b)
        def _backward():
            self.grad +=1.0*out.grad
            other.grad+=1.0*out.grad
        out._backward=_backward
        return out
    
    def __mul__(self,other):
        out=Value(self.data*other.data,(self,other),'*')#Introduces multiplication to the class a*b-> a.__mul__(b)
        def _backward():
            self.grad += other.data*out.grad
            other.grad += self.data*out.grad
        out._backward=_backward
        return out
    
    
    def __truediv__(self, other):
        out=Value(self.data/other.data,(self,other),'/')#Introduces true division to the class a*b-> a.__mul__(b)
        def _backward():
            self.grad += (1/other.data)*out.grad
            other.grad += (1/other.data)*out.grad
        out.backward=_backward
        return out
    
    def __floordiv__(self, other):
        out=Value(self.data//other.data,(self,other),'//')#Introduces soft division to the class a*b-> a.__mul__(b)
        def _backward():
            self.grad += (1//other.data)*out.grad
            other.grad += (1//other.data)*out.grad
        out.backward=_backward
        return out
    
    def __pow__(self, other):
        out=Value(self.data**other.data,(self,other),'**')#Introduces power to the class a*b-> a.__pow__(b)
        def _backward():
            self.grad += other.data*(self.data**(other.data-1))
            other.grad += self.data*(other.data**(self.data-1))
        out._backward=_backward
        return out 
    def __neg__(self):
        out=Value(self.data*(-1))
        def _backward():
            self.grad+=(-1.0)*out.grad
        out._backward=_backward
        return out
    def __sub__(self, other):
         out=Value(self.data-other.data)
         def _backward():
             self.grad+=1.0*(out.grad)
             other.grad+=(-1.0)*(out.grad)
         out._backward=_backward
         return out
    def exp(self):
        out=Value(math.exp(self.data),(self,),f'exp({self.label})')
        def _backward():
            self.grad+=out.data*out.grad
        out._backward=_backward
        return out
    def tanh(self):
        out=Value(math.tanh(self.data),(self,),f'tanh{self.label}')
        def _backward():
            self.grad+=(1-out.data**2)*out.grad
        out._backward=_backward
        return out

def trace(v):#defining the trace function
    nodes, edges =set() , set()#Nodes and edges gotta be set so we wouldn't have any duplicates or overlap
    def backward(v):
        v.grad=1
        for child in v._prev:
            child._backward()
        
    def build(v):#defining the build function
        if v not in nodes:#checking if the input is alreadu in the nodes
            nodes.add(v)#if not we add it to the nodes
            for child in v._prev:#we add objects that led us into v like if v=a*b children will be a and b
                edges.add((child,v))#we add edges between the children and the v
                build(child)#we do the same to the descendants until everything is stored in the nodes
    build(v)#builds nodes and edges structure for v
    backward(v)
    return nodes, edges
def draw_dot(root):#
    dot=Digraph(format='png',graph_attr={'rankdir':'LR'})#dot is a digraph in a png format that's read from left to right
    nodes, edges =trace(root)#we introduce nodes and edges and trace every element in it 
    for n in nodes:
        uid=str(id(n))#giving every single node its own id
        dot.node(name=uid,label=f"{{ {n.label} | data {n.data:.4f} | grad {n.grad:.4f}}}" , shape='record')#Gives the structure of the variable nodes and :.4f literally means 4 digits after the dot
        if n._op:
            dot.node(name=uid + n._op ,label=n._op ,shape='record')#creates a node in the diagraph for the operators
            dot.edge(uid+n._op,uid)#links each operator with its factors
    for n1 , n2 in edges:
        dot.edge(str(id(n1)) , str(id(n2)) + n2._op)#links each element with its operator
    return dot

    
    return 0;
def neuron():
    x1=Value(2.0); x1.label='x1'
    x2=Value(0.0); x2.label='x2'
    w1=Value(-3.0); w1.label='w1'
    w2=Value(1.0); w2.label='w2'
    b=Value(6.8813735870195432); b.label='b'
    x1w1=x1*w1; x1w1.label='x1w1'
    x2w2=x2*w2; x2w2.label='x2w2'
    x1w1x2w2=x1w1+x2w2 ; x1w1x2w2.label='x1w1w2w2'
    n=x1w1x2w2+b ;n.label='n'
    o=n.tanh();o.label='o'
    draw_dot(o).render('neuron',view=1)    