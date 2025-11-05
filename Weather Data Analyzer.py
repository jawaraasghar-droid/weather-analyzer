# Create a small weather dataset for one week.
# Each record should include the day, temperature, humidity, and wind speed.
# Decide whether you’ll keep it in a text file or directly in your program.
week=[['temperature: thirty-two °C', 32, 'humidity: forty-five percent',45, 'wind speed: twelve km/h',12],
        ['temperature: thirty °C',30, 'humidity: sixty percent', 60,'wind speed: ten km/h',10],
 ['temperature: twenty-eight °C',28, 'humidity: forty percent', 40,'wind speed: eight km/h',8],
['temperature: forty-one °C',41, 'humidity: thirty percent',30, 'wind speed: fourteen km/h',14],
 ['temperature: thirty-six °C',36,' humidity: fifty-five percent',55, 'wind speed: nine km/h',9],
['temperature: twenty-five °C',25, 'humidity: seventy percent' ,70, 'wind speed: seven km/h',7],
 ['temperature: thirty-three °C',33, 'humidity: fifty percent',50, 'wind speed: eleven km/h',11]]
def imp_data():
    avg_temp=0
    count=0
    avg_humidity=0
    L=[]
    mx_speed=[]
    for i in week:
        avg_temp+=i[1]
        count+=1
        avg_humidity+=i[3]
     
        for s in i:
            if s==i[1]:
                L.append(s)
            if s==i[5]:
                mx_speed.append(s)
    print('highest temperature of the week is: ', max(L))
    print('highest wind speed of the week is: ', max(mx_speed))
    print('averge humidity is : ', avg_humidity/count)             
    print('average temperature is: ', avg_temp/count)
imp_data()
