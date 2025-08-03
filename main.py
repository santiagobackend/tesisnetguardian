from tkinter import Tk, Label, Button,Entry, Frame, END
import pandas as pd

ventana = Tk()
ventana.config(bg='black')
ventana.geometry('560x388')
ventana.resizable(0,0)
ventana.title('TELCO')
customerID,Gender,Tenure,correo1,telefono1 = [],[],[],[],[]
#El archivo se llama Telco.xlsx

#Leemos los datos del archivo
df = pd.read_excel('Telco.xlsx')

#Creamos un frame para colocar los distintos elementos
frame = Frame(ventana)
frame.pack()

# Creamos las etiquetas para los datos
label1 = Label(frame, text='Customer ID:')
label1.grid(row=1, column=1)

label2 = Label(frame, text='Gender:')
label2.grid(row=2, column=1)

label3 = Label(frame, text='Tenure:')
label3.grid(row=3, column=1)

label4 = Label(frame, text='PaymentMethod:')
label4.grid(row=4, column=1)

label5 = Label(frame, text='MonthlyCharges:')
label5.grid(row=5, column=1)

label6 = Label(frame, text='Churn:')
label6.grid(row=6, column=1)

# Creamos los campos para ingresar los datos
campo1 = Entry(frame)
campo1.grid(row=1, column=2)

campo2 = Entry(frame)
campo2.grid(row=2, column=2)

campo3 = Entry(frame)
campo3.grid(row=3, column=2)

campo4 = Entry(frame)
campo4.grid(row=4, column=2)

campo5 = Entry(frame)
campo5.grid(row=5, column=2)

campo6 = Entry(frame)
campo6.grid(row=6, column=2)

#Funcion para guardar los datos
def guardar():
    customerID.append(campo1.get())
    Gender.append(campo2.get())
    Tenure.append(campo3.get())
    PaymentMethod.append(campo4.get())
    MonthlyCharges.append(campo5.get())
    Churn.append(campo6.get())
    limpiar()
    print('Datos guardados con éxito')

#Funcion para limpiar las entradas
def limpiar():
    campo1.delete(0, END)
    campo2.delete(0, END)
    campo3.delete(0, END)
    campo4.delete(0, END)
    campo5.delete(0, END)
    campo6.delete(0, END)

#Funcion para imprimir los datos
def imprimir():
    print('Customer ID: ', customerID)
    print('Gender: ', Gender)
    print('Tenure: ', Tenure)
    print('PaymentMethod: ', PaymentMethod)
    print('MonthlyCharges: ', MonthlyCharges)
    print('Churn: ', Churn)

#Funcion para obtener el cliente con mayor facturación
def reporte1():
    df.sort_values(by=['MonthlyCharges'], ascending=False)
    print('El cliente con mayor facturación es:', df['customerID'][0])

#Funcion para obtener el total y porcentaje de ingresos por Churn
def reporte2():
    total = df.groupby('Churn')['MonthlyCharges'].sum()
    porcentaje = df.groupby('Churn')['MonthlyCharges'].mean()*100
    print('MonthlyCharges:')
    print(total)
    print('No: ', porcentaje[0], '%, Yes: ', porcentaje[1], '%')

#Funcion para obtener el total y porcentaje de ingresos por PaymentMethod
def reporte3():
    total = df.groupby('PaymentMethod')['MonthlyCharges'].sum()
    print('MonthlyCharges:')
    print(total)

#Funcion para obtener el total y porcentaje de ingresos por Gender
def reporte4():
    total = df.groupby('Gender')['MonthlyCharges'].sum()
    print('MonthlyCharges:')
    print(total)

#Funcion para obtener los 5 primeros y 5 ultimos registros
def reporte5():
    primeros = df.head(5)
    ultimos = df.tail(5)
    print('Los 5 primeros registros son:')
    print(primeros)
    print('Los 5 últimos registros son:')
    print(ultimos)

#Creamos los botones
boton1 = Button(frame, text='Guardar', command=guardar)
boton1.grid(row=7, column=1)

boton2 = Button(frame, text='Imprimir', command=imprimir)
boton2.grid(row=7, column=2)

boton3 = Button(frame, text='Reporte 1', command=reporte1)
boton3.grid(row=8, column=1)

boton4 = Button(frame, text='Reporte 2', command=reporte2)
boton4.grid(row=8, column=2)

boton5 = Button(frame, text='Reporte 3', command=reporte3)
boton5.grid(row=9, column=1)

boton6 = Button(frame, text='Reporte 4', command=reporte4)
boton6.grid(row=9, column=2)

boton7 = Button(frame, text='Reporte 5', command=reporte5)
boton7.grid(row=10, column=1)

ventana.mainloop()



