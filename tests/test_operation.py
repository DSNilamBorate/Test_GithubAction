from src.math_operations import add,sub

def test_add():
    assert add(2,3) == 5    ## assert function check that add functions give 5 or not if it gives returs True
    assert add(-1,1) == 0
   
    
    
def test_sub():
    assert sub(5,3) == 2
    assert sub(4,3) == 1
    assert sub(3,3) == 0
    assert sub(2,3) == -1
    