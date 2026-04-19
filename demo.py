# يقرا الموجود في الملف وبعد انتهاء الكود يغلق الملف لوحده
# with open('data.txt') as my_file:
#     content = my_file.read()
#     print(content)


# my_file = open('data.txt')
# content = my_file.read()
# print(content)
# my_file.close()

# يكتب داخل الملف ولو ما كان في ملف اصلا ينشا ملف ويكتب فيه والدبل يو للكتابة فقط
# with open('data.txt','w') as my_file:
#     my_file.write('hi yuosf')

# with open('my_data.txt','w+') as file:
#     file.write('hi there, what is up')
#     file.seek(0)
#     content = file.read()
#     print(content)



# with open('./user_data/data.txt', 'w+') as x:
#     x.write('hi there')
#     x.seek(0)
#     print(x.read())


with open('../folder/data.txt', 'w+') as y:
    y.write('hi there')
    y.seek(0)
    print(y.read())















with open('yuosf.txt', 'w+') as my_name:
    my_name.write('I am yuosf, I am 22 years')
    my_name.seek(12)
    print(my_name.read())







