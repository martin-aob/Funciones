#14  traductor de  3 lineas de codigo

from googletrans import Translator
traductor = Translator()
print(traductor.translate("esto es algo de Python", dest="en").text)