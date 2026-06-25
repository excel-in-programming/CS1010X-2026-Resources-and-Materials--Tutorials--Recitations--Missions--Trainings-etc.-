##def test():
##    try:
##        try:
##            raise ValueError
##            print(1)
##        except ValueError:
##            print(2)
##            raise NameError
##            raise ValueError
##        except NameError:
##            print(4)
##    except:
##        print(5)
##        raise NameError
##    else:
##        print(6)
##        #raise ValueError
##
##try:
##    try:
##        raise ValueError
##        print(1)
##    except ValueError:
##        print(2)
##        raise NameError
##        raise ValueError
##    except NameError:
##        print(4)
##except:
##    print(5)
##    #raise NameError
##else:
##    print(6)
##    #raise ValueError


class MyError(Exception):
    def __init__(self, value):
        self.value = value
    def __str__(self):
        return repr(self.value)

def divide_test(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("division by zero!")
        raise MyError("MyError division!")
    except TypeError:
        print("wrong type for divide!")
    except:
        print("unknown error occurs!")
    else:
        print("result is", result)
    finally:
        print("executing finally")


##try:
##    divide_test(2,0)
##except MyError as err:
##    print(err)
    

##def divide_test(x, y):
##    try:
##        result = x / y
##    except ZeroDivisionError:
##        print("division by zero!")
##    except TypeError:
##        print("wrong type for divide!")
##    except:
##        print("unknown error occurs!")
##    else:
##        print("result is", result)
##    finally:
##        print("executing finally")
##





    
