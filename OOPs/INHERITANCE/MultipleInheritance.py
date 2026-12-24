# When there is one child class and inherit the properties of two parent classes

# lets understand tit with example of today pakistan politics

class JINNAH() :
    Quality = "JINNAH HAVE QUALITY OF LEADERSHIP"

class GANDHI() :
    Quality1 = "Gandhi easily convenience others"

class BACHA_KHAN() :
    Quality2 = "Have extra patients"

class IMRAN_KHAN(JINNAH, GANDHI, BACHA_KHAN) :
    Quality3 = "Imran Khan have all these qualities with also some other qualities"

subcontinent = IMRAN_KHAN()
print(subcontinent.Quality)
print(subcontinent.Quality1)
print(subcontinent.Quality2)
print(subcontinent.Quality3)

# I created these classes(JINNAH, GANDHI, BACHA_KHAN, IMRAN_KHAN)
# Then i created object(subcontinent) for class(IMRAN_KHAN)
# And print all variable that in other class and inherit to the imran khan class
# his is MULTIPLE_INHERITANCE