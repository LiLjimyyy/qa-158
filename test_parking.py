from parking import *

def test_parking_fee_158():
    assert parking_fee(4) == 16  #normal
    assert parking_fee(2) == 0    #boundary
    assert parking_fee(3) == 8    #boundary
    assert parking_fee(6) == 32   #max_boundary
    assert parking_fee(7) == 40   #max_boundary MAX=40  5 * 8 = 40
    assert parking_fee(8) == 40   #max_boundary
    assert parking_fee(0) == 0    #special

def test_is_valid_code_158():
    assert is_valid_code({"abcdegfh"}) is False #boundary
    assert is_valid_code({"abcdegfhj"}) is False #boundary
    assert is_valid_code({"abcdegfhzvar"}) is False #normal
    assert is_valid_code({"abcdegfhzxcvbnmljd"}) is False  #normal
    assert is_valid_code({""}) is False          #special
    assert is_valid_code({"a b c d "}) is False  #special
