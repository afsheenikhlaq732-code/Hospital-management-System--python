class Hospitalpatient:
    def __init__(self, name, patient_id, age, daily_charges,patient_disability):
        self.name = name
        self.age = age
        self.patient_id = patient_id
        self.daily_charges = daily_charges
        self.patient_disability=patient_disability

    def display_info(self):
        print("name:", self.name)
        print("age:", self.age)
        print("patient_id:", self.patient_id)
        print("daily_charges:", self.daily_charges)
        print("patient_disability:",self.patient_disability)
    def check_eligibility(self):
            if self.age<=60:
                print("eligible for checkup")
            else:
                print("not eligible for checkup")
    def age_group(self):
        if 0<=self.age<=18: 
            print("catagory:child")
        else:
            print("catagory:adult")
    def bill_amount(self,days):
        total=self.daily_charges*days                
    def check_disability(self):
             if self.patient_disability == True:
                    print("discount 50% in hospital bill")
             elif  not self.patient_disability == False:
                    print("zero discount:")
             else:
                    print("no discount and pay hospital bill")


p1=Hospitalpatient("burak","NA78",70,3000,False)
p1.display_info()
p1.check_disability()
p1.check_eligibility()
p1.age_group()
p1.bill_amount(7)


 









































