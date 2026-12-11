\# Kredit bashorat loyihasi



Kredit ma'lumotlari asosida har bir tuman uchun keyingi oyda beriladigan kredit summasini bashorat qiladi. Bashorat avtomatik ishlaydi, natija PostgreSQL'ga yoziladi va Apache Superset dashboard'ida ko'rsatiladi.



\## Tuzilma

\- predict.py - bashorat kodi (LinearRegression)

\- requirements.txt - Python kutubxonalari

\- Dockerfile - konteyner, predict.py ni har soatda ishga tushiradi

\- sql/credit\_dashboard.sql - Superset uchun asosiy dataset

\- sql/fakt\_vs\_bashorat.sql - fakt va bashorat solishtiruvi dataseti

\- superset/ - dashboard eksporti (zip)



\## Bashorat qanday ishlaydi

1\. credit\_data\_clean jadvalidan kreditlar o'qiladi.

2\. Har bir tuman bo'yicha oylik summa hisoblanadi.

3\. LinearRegression oylik trendni o'rganib, keyingi oy summasini bashorat qiladi.

4\. Natija credit\_forecast jadvaliga yoziladi (district, oy, bashorat\_summa, yaratilgan\_vaqt).

5\. Konteyner buni har soatda takrorlaydi.



\## Ishga tushirish (Docker kodni GitHub'dan oladi)

docker build -t credit-predict https://github.com/MalikaMusulmonova/credit-project.git#main

docker run -d --restart unless-stopped --name credit\_predict -e DB\_PASSWORD=<parol> credit-predict



Tekshirish: docker logs credit\_predict



\## Superset

1\. localhost:8088 ni oching.

2\. Lab5\_CreditData ulanishi orqali sql/ papkadagi so'rovlardan dataset yarating.

3\. Tayyor dashboard'ni superset/ papkadagi zip orqali import qiling: Dashboards -> Import.



\## Dashboard

Jami kredit summasi, kredit turlari va manbalari ulushi, oyma-oy dinamika, tumanlar bo'yicha taqsimot hamda keyingi oy uchun Fakt vs Bashorat. Filtrlar: tuman, kredit turi, kredit manbasi.

