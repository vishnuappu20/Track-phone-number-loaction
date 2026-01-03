import phonenumbers  # import the phonenumbers library to work with phone number data
from phonenumbers import geocoder  #  import the geocoder module from phonenumbers library to get location details
import folium  # import folium library to create interactive maps
from test import number # import the phone number from test.py file

key="xxxxxxxxxxxxxxxxxxxxxxxxx"# API key for OpenCage Geocode service

check_number = phonenumbers.parse(number) # parse the phone number to get its details
number_location = geocoder.description_for_number(check_number,"en") # provide the description of the number in english language  
print(number_location)


from phonenumbers import carrier # import the carrier module from phonenumbers library to get service provider details
service_provider = phonenumbers.parse(number)# parse the number to get the service provider details
print(carrier.name_for_number(service_provider,"en")) # provide the service provider name in english language

from opencage.geocoder import OpenCageGeocode # import OpenCageGeocode from opencage.geocoder to get latitude and longitude details
geocoder = OpenCageGeocode(key) # create an instance of OpenCageGeocode with the provided API key
query = str(number_location) # convert the number location to string format
results = geocoder.geocode(query) # get the geocode results for the query
lat = results[0]['geometry']['lat'] # extract latitude from the results
lng = results[0]['geometry']['lng'] # extract longitude from the results
print(lat,lng) # print the latitude and longitude




map_loaction = folium.Map(location=[lat,lng],zoom_start=9) # create a map centered at the latitude and longitude with a zoom level of 9
folium.Marker([lat,lng],popup=number_location).add_to((map_loaction)) # add a marker to the map at the latitude and longitude with a popup showing the number location
map_loaction.save("location.html") # save the map to an HTML file named location.html
