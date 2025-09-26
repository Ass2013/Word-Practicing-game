import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
import random 
import time

duration = 3  # секунды записи
sample_rate = 44100

print('🙂Добро Пожаловать!!!🤗')
time.sleep(1)
print('ты прибыл в игру слов!!!🤠')
time.sleep(1)

points = (0)

nolevel = ['да']
easy = ["привет", "спасибо", "пожалуйста", "мне", "дом", "вода", "машина", "сегодня", "завтра", "кот", "собака", "яблоко", "молоко", "солнце","книга", "машина", "ребенок", "мальчик", "женщина", "день", "год", "жизнь", "рука", "глаз"]
medium =  ["банан", "школа", "друг", "окно", "жёлтый", "Диван", "Вода", "Стол", "дверь", "кравать"]
hard = ["технология", "университет", "информация", "произношение", "воображение", "Буквально", "Иронично", "Независимо", "Полковник", "Озадаченный", "Бескорыстный", "Чудовищность", "Беззастенчивый"]

hardness = (nolevel)


select = input('Какой уровень(1,2,3)?')
time.sleep(1)
if select == '1':
    hardness = (easy)
elif select == '2':
    hardness = (medium)
elif select == '3':
    hardness = (hard)
else:
    print('Неt такого уровня')
    time.sleep(1)


question = input('На каком языке будеш говорить? Английский(1), Итальянский(2)')
time.sleep(1)
language = ('ru')

if question == 'Английский' or question == 1:
        language = ('en')

elif question == 'Итальянский' or question == 2:
        language = ('it')
   
#elif question == 'Испанский':
        #language = ('es')

else:
        input('такого выбара не существует, напиши: Английский(1), Итальянский(2)')
        time.sleep(1)

for i in range(3):
    word = random.choice(hardness)
    print(f'Твоё слово', word )

    print(word)
    time.sleep(5)
    print("Говори...📢")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...💭")
    time.sleep(1)       

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language = language)
        print("Ты сказал💬:", text)

    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.✖️")
        break
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
        break
    
    translated = GoogleTranslator(source = 'auto', target = 'ru').translate(text)

    print(translated)

    if translated.lower() == word:
        print('правильно✔️')
        points +=1
    else:
        print('не правильно🤔')

if points >= 3:
     time.sleep(1)
     print('Ты выиграл!!!🥳🥳🥳🥳')
elif points == 2:
     time.sleep(1)
     print('Можешь лучше!!!😉😉')
else:
     time.sleep(1)
     print('попробуй ещё раз!!🙂')
