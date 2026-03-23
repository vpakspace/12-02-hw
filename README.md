# Домашнее задание к занятию «SQL. Часть 1» — Пак Владислав

---

## Задание 1

Получите уникальные названия районов из таблицы с адресами, которые начинаются на "K" и заканчиваются на "a" и не содержат пробелов.

```sql
SELECT DISTINCT district
FROM address
WHERE district LIKE 'K%a'
  AND district NOT LIKE '% %';
```

![Задание 1](img/task1.png)

---

## Задание 2

Получите из таблицы платежей за прокат фильмов информацию по платежам, которые выполнялись в промежуток с 15 июня 2005 года по 18 июня 2005 года включительно и стоимость которых превышает 10.00.

```sql
SELECT payment_id, customer_id, staff_id, rental_id, amount, payment_date
FROM payment
WHERE payment_date BETWEEN '2005-06-15 00:00:00' AND '2005-06-18 23:59:59'
  AND amount > 10.00;
```

![Задание 2](img/task2.png)

---

## Задание 3

Получите последние пять аренд фильмов.

```sql
SELECT rental_id, rental_date, inventory_id, customer_id, return_date, staff_id
FROM rental
ORDER BY rental_date DESC
LIMIT 5;
```

![Задание 3](img/task3.png)

---

## Задание 4

Одним запросом получите активных покупателей, имена которых Kelly или Willie. Буквы в фамилии и имени — в нижний регистр, замена 'll' на 'pp'.

```sql
SELECT customer_id,
       REPLACE(LOWER(first_name), 'll', 'pp') AS first_name,
       LOWER(last_name) AS last_name,
       email, active
FROM customer
WHERE active = 1
  AND (first_name = 'Kelly' OR first_name = 'Willie');
```

![Задание 4](img/task4.png)

---

## Задание 5*

Выведите Email каждого покупателя, разделив значение Email на две отдельных колонки: до @ и после @.

```sql
SELECT customer_id,
       SUBSTRING_INDEX(email, '@', 1) AS email_username,
       SUBSTRING_INDEX(email, '@', -1) AS email_domain
FROM customer;
```

![Задание 5](img/task5.png)

---

## Задание 6*

Доработайте запрос из предыдущего задания: первая буква заглавная, остальные строчные.

```sql
SELECT customer_id,
       CONCAT(UPPER(LEFT(SUBSTRING_INDEX(email, '@', 1), 1)),
              LOWER(SUBSTRING(SUBSTRING_INDEX(email, '@', 1), 2))) AS email_username,
       CONCAT(UPPER(LEFT(SUBSTRING_INDEX(email, '@', -1), 1)),
              LOWER(SUBSTRING(SUBSTRING_INDEX(email, '@', -1), 2))) AS email_domain
FROM customer;
```

![Задание 6](img/task6.png)
