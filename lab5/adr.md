# ADR (Завдання 5): Модульний моноліт із виділеним Billing-сервісом та Data Access Layer

## Контекст
Для сервісу прокату електросамокатів (до 400 одночасних активних поїздок, `p95 <= 1.0 с`, 4 таблиці БД із Завдання 1) потрібно обрати архітектурну структуру модулів та спосіб інтеграції з платіжним шлюзом.

## Розглянуті варіанти
1. **Мікросервіси з окремими БД**: Надмірна складність для 4 зв'язаних таблиць (`USER`, `STATION`, `SCOOTER`, `RENTAL`), з'являються розподілені транзакції між зміною `SCOOTER.station_id` і закриттям `RENTAL.end_time`.
2. **Модульний моноліт (`UI → API Gateway → 3 доменні сервіси → Data Access Layer → PostgreSQL DB`)**: Чіткий поділ відповідальності через `provided`/`required`-інтерфейси (`IRentalCore`, `IStationQuery`, `IBillingControl`), але з локальними SQL-транзакціями в одній БД.

## Обране рішення та наслідки
Обрано **варіант 2 (модульний моноліт із виділеним `Billing & Payment Service` та `Data Access Layer`)**:
- Оновлення `RENTAL.end_time`, `total_cost` та `SCOOTER.station_id` виконуються атомарно через `Data Access Layer` (`IRentalRepo`, `IStationRepo`).
- Політика `TLS 1.3` (`NFR-04`) і обмеження навантаження `429` понад 400 активних поїздок (`NFR-02`) зосереджені в `API Gateway`.
- Робота з зовнішнім `Payment Gateway` (вихідні запити `IPaymentGatewayAPI` та вхідні вебхуки `IPaymentWebhookAPI` за `RENTAL.id`) ізольована в `Billing & Payment Service` без зміни схеми БД Завдання 1.