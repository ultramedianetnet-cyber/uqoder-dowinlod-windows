# UQoder MS Desktop 1.0.0

Windows 10/11 x64 uchun https://uqoder.vercel.app/ saytini Microsoft Edge orqali alohida oynada ochadi. Internet zarur. Edge topilmasa, foydalanuvchi roziligi bilan standart brauzer ochiladi. Kirish va sayt ruxsatlarini brauzer boshqaradi.

## Ishlatish

- Setup faylini oching va Yes tugmasini bosing. Ish stoli va Start menyusida UQoder MS Desktop yorliqlari paydo bo‘ladi.
- O‘rnatmasdan ishlatish uchun Setup so‘zi bo‘lmagan EXE faylini oching.
- Olib tashlash uchun Setup faylini qayta oching, No va so‘ng Yes tugmalarini bosing. Saytdagi hisobingiz va brauzer ma’lumotlari saqlanadi.
- O‘rnatish joyi %LOCALAPPDATA%\UQoderMS.Desktop. Texnik parametrlar /S (ovozsiz o‘rnatish), /remove /S (ovozsiz olib tashlash). Chiqish kodlari 0 muvaffaqiyat, 1 xato, 2 bekor qilingan.
- Bu versiyada raqamli imzo yo‘q. Windows SmartScreen ogohlantirishi mumkin. Microsoft Store uchun alohida imzolash va tasdiqlash talab qilinadi. Deskifier funksiyalari, jumladan tray va avtomatik yangilash, bu versiyaga kiritilmagan.

## Yig‘ish

Linux x86-64, Python 3, GCC va i386pep ni qo‘llaydigan GNU binutils kerak. Loyiha papkasida python3 build.py va python3 verify.py buyruqlarini bajaring. Natija out papkasida.

GitHub Actions ichida Windows x64 vazifasi main tarmog‘iga kod yuborilganda paketlarni yig‘adi va Windows muhitida o‘rnatish, yorliqlar va olib tashlashni tekshiradi. Run workflow orqali main tarmog‘ida qo‘lda ishga tushirilsa, muvaffaqiyatli sinovdan keyin v1.0.0 relizini ham yaratadi.
