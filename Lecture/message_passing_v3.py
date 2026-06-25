##################################################################################
################################ message passing #################################
#                                message passing
#
# Lecture 11
#
#
import math

# Rectangular
def make_from_real_imag(x, y):
    def make_from_real_imag_helper(op):
        if op == 'real_part':
            return x
        elif op == 'imag_part':
            return y
        elif op == 'magnitude':
            return math.hypot(x, y)
        elif op == 'angle':
            print("here")
            return math.atan(y / x)
        else:
            raise Exception("Unknown op -- make_from_real_imag" + op)
    return make_from_real_imag_helper

# Polar
def make_from_mag_ang(r, angle):
    def make_from_mag_ang_helper(op):
        if op == 'real_part':
            return r * math.cos(angle)
        elif op == 'imag_part':
            return r * math.sin(angle) 
        elif op == 'magnitude':
            return r
        elif op == 'angle':
            return angle
        else:
            raise Exception("Unknown op -- make_from_real_imag" + op)
    return make_from_mag_ang_helper

#
# Common to both rectangular and polar
#
def real_part(z):
    return z('real_part')

def imag_part(z):
    return z('imag_part')

def magnitude(z):
    return z('magnitude')

def angle(z):
    return z('angle')

#
# E.g. add
#
def add_complex(z1, z2):
    real1 = real_part(z1)
    imag1 = imag_part(z1)
    real2 = real_part(z2)
    imag2 = imag_part(z2)
    return make_from_real_imag(real1 + real2, imag1 + imag2)

# Substract....

# multiply ....

# divide .....

print("************* ABOVE ARE WHAT SYSTEM PROGRAMMER WRITES ******")

print("************* BELOW ARE WHAT APPLICATION PROGRAMMER WRITES ******")

print("")
print("=========== Message Passing ===========")
print("")
zz1 = make_from_real_imag(3,4)
ww1 = make_from_mag_ang(5, 0.9272952180016122)
print("zz1:", zz1)
print("ww1:", ww1)
print(angle(zz1))
print(angle(ww1))
print(magnitude(zz1))
print(magnitude(ww1))

print("")
zz2 = make_from_real_imag(3,4)
ww2 = make_from_mag_ang(5, 0.9272952180016122)
print("zz2:", zz2)
print("ww2:", ww2)
print(angle(zz2))
print(angle(ww2))
print(magnitude(zz2))
print(magnitude(ww2))

# Example of additions of different representation
#
print("")
print("adding 2 complex numbers of possibly different representations.")
print( real_part(add_complex(zz1, ww1)), imag_part(add_complex(zz1, ww1)))
print( real_part(add_complex(zz1, zz2)), imag_part(add_complex(zz1, zz2)) )
print( real_part(add_complex(zz1, ww2)), imag_part(add_complex(zz1, ww2)) )
print( real_part(add_complex(ww1, zz2)), imag_part(add_complex(ww1, zz2)))
print( real_part(add_complex(ww1, ww2)), imag_part(add_complex(ww1, ww2)) )
print( real_part(add_complex(zz2, ww2)), imag_part(add_complex(zz2, ww2)) )




