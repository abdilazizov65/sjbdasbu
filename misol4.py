gap = set(input(": ").split())
harflar=set()
for soz in gap:
    for harf in soz:
        if harf=='a' or harf=='e' or harf=='o' or harf=='u' or harf=='i':
            harflar.add(harf)
print(len(harflar),"ishlatilgan unlilar soni")
if len (harflar)== 5:
    print("hamma unlilar ishlatildi")
else:
    print({'a','e','i','o','u'}-harflar,"shu unlilar ishlatilmadi")