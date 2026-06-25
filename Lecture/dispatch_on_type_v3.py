import math
####################### Tagging ###############################
#
#
# tagging approach
#
def attach_tag(type_tag, contents):
    return (type_tag, ) + contents 

def type_tag(datum):
    if type(datum)==tuple and len(datum)==3:
        return datum[0]
    else:
        raise Exception("Bad tagged datum -- type_tag" + str(datum))

def contents(datum):
    if type(datum)==tuple and len(datum)==3:
        return datum[1:]
    else:
        raise Exception("Bad tagged datum -- contents" + str(datum))

def is_rectangular(z):
    return type_tag(z) =="rectangular"

def is_polar(z):
    return type_tag(z) =="polar"

#
# Ben's rectangular code
#
def make_from_real_imag_rectangular(x, y):
    return attach_tag("rectangular",(x, y))

def real_part_rectangular(z):
    return z[1]

def imag_part_rectangular(z):
    return z[2]

def magnitude_rectangular(z):
    return math.hypot(real_part_rectangular(z),imag_part_rectangular(z))

def angle_rectangular(z):
    return math.atan(imag_part_rectangular(z)/real_part_rectangular(z))

def make_from_mag_ang_rectangular(r, a):
    return make_from_real_imag_rectangular(r*math.cos(a),r*math.sin(a))

#
# Alyssa's polar code
#
def make_from_mag_ang_polar(r, a):
    return attach_tag("polar", (r, a))

def real_part_polar(z):
    return magnitude(z) * math.cos(angle_polar (z))

def imag_part_polar(z):
    return magnitude(z) * math.sin(angle_polar(z))

def magnitude_polar(z):
    return z[1]
	
def angle_polar(z):
    return z[2]

def make_from_real_imag_polar(x, y):
    return make_from_mag_ang_polar(math.hypot(x, y), math.atan(y / x))


###################################################################
#
# Generic operators
#
#
# E.g. real_part
#
def real_part(z):
    if is_rectangular(z):
        return real_part_rectangular(z)
    elif is_polar(z):
        return real_part_polar(z)
    else:
        raise Exception("Unknown type -- real_part"+ z)

def imag_part(z):
    if is_rectangular(z):
        return imag_part_rectangular(z)
    elif is_polar(z):
        return imag_part_polar(z)
    else:
        raise Exception("Unknown type -- real_part"+ z)

def magnitude(z):
    if is_rectangular(z):
        return magnitude_rectangular(z)
    elif is_polar(z):
        return magnitude_polar(z)
    else:
        raise Exception("Unknown type -- real_part"+ z)

def angle(z):
    if is_rectangular(z):
        return angle_rectangular(z)
    elif is_polar(z):
        return angle_polar(z)
    else:
        raise Exception("Unknown type -- real_part"+ z)

#
# E.g. add
#
def add_complex(z1, z2):
    real1 = real_part(z1)
    imag1 = imag_part(z1)
    real2 = real_part(z2)
    imag2 = imag_part(z2)
    return make_from_real_imag_rectangular(real1 + real2, imag1 + imag2)

# Substract....

# multiply ....

# divide .....

print("************* ABOVE ARE WHAT SYSTEM PROGRAMMER WRITES ******")

print("************* BELOW ARE WHAT APPLICATION PROGRAMMER WRITES ******")


################# below are done by application programmer (ourselves)
print("")
print("=========== Dispatch on Types ===========")
print("")
print("Polar Representation - tagging")
zz1 = make_from_real_imag_polar(3,4)
ww1 = make_from_mag_ang_polar(5, 0.9272952180016122)
print(zz1)
print(ww1)
print(angle(zz1))
print(angle(ww1))
print(magnitude(zz1))
print(magnitude(ww1))

print("")
print("Rectangular Representation - tagging")
zz2 = make_from_real_imag_rectangular(3,4)
ww2 = make_from_mag_ang_rectangular(5, 0.9272952180016122)
print(zz2)
print(ww2)
print(angle(zz2))
print(angle(ww2))
print(magnitude(zz2))
print(magnitude(ww2))


print("")
print("adding 2 complex numbers of possibly different representations.")
print( add_complex(zz1, ww1) )
print( add_complex(zz1, zz2) )
print( add_complex(zz1, ww2) )
print( add_complex(ww1, zz2) )
print( add_complex(ww1, ww2) )
print( add_complex(zz2, ww2) )


