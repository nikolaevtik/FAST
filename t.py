# s = "Век живи, век учись - дураком помрешь."
# import math
# print(s.startswith("дурак", 22)) 
# print("RpJO5CMaN"[::-1].istitle()) 
# print("RpJO5CMaN"[::-2]) 
# print(bool(1))
# print(True * (True + True) ** 4 )
# my_dict = dict(([5, 'fifth'], [6, 'sixth']))
# print(my_dict)
# tp = (1,2, [3,4,5])
# dc = {str(tp): "кортеж"}
# print(dc)
# print(math)
# print(str(math))

# d = {1:'1', 0:'0',2:'2'}
# if 1 in d:
#     print('YES')
# if (not 1) in d:
#     print('YES')    
# if 3 not in d:
#     print('YES')        
# if (not 1) not in d:
#     print('YES')
# else:
#     print('NO')          

# heights = {'Mbappé': 1.8, 'Sommer': 1.83, 'Cheryshev': 1.79, 'Foden': 1.71}
# print(min(heights))
# print(max(heights))

# keypad = (' ', '.,?!:', 'ABC', 'DEF', 'GHI',
#           'JKL', 'MNO', 'PQRS', 'TUV', 'WXYZ')

# # Создаём кэш для мгновенного доступа
# cache = {c: str(i) * (s.index(c) + 1) 
#          for i, s in enumerate(keypad) 
#          for c in s}
# print(cache)
# print(''.join(cache.get(c, '') for c in input().upper()))
print('a    b'.split('a '))