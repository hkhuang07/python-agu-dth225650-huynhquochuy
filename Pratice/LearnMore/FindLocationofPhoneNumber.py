import phonenumbers
from phonenumbers import geocoder
phone_num1 = phonenumbers.parse("+84924202149")
phone_num2 = phonenumbers.parse("+918878586271")
phone_num3 = phonenumbers.parse("+12136574429")
phone_num4 = phonenumbers.parse("+917294536271")

print("\nPhone Numbers Location")
print(geocoder.description_for_number(phone_num1,"en"));
print(geocoder.description_for_number(phone_num2,"en"));
print(geocoder.description_for_number(phone_num3,"en"));
print(geocoder.description_for_number(phone_num4,"en"));