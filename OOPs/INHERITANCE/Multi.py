# MULTI_LEVEL INHERITANCE

# class World :
#     @staticmethod
#     def Administration (self, PM, PRESIDENT) :
#         self.prime_minister = PM
#         self.President = PRESIDENT
#     @staticmethod
#     def PROVINCES(self) :
#         print("Some Countries have provinces")

# class Continents(World) :
#     @staticmethod
#     def country (self, Name) :
#         self.name = Name
#         print("The Country name is ", Name)

# class PAKISTAN(Continents) :
#     @staticmethod
#     def PrimeMinister() :
#         print("ONE AND ONLY IMRAN KHAN ❤️‍🔥")

# country1 = PAKISTAN("IMRAN KHAN", "Arif Alvi")
# country1.Administration()

class Country :
    @staticmethod
    def pakistan() :
        print("Our beloved Country")

class America(Country) :
    @staticmethod
    def President() :
        print("Donald Trump")

class India(America) :
    @staticmethod
    def situation() :
        print("Normal")

Country1 = India()
Country1.pakistan()
Country1.situation()
America.President()
Country.pakistan()

# This is somehow an example of multi_Inheritance...