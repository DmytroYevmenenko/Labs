# Специфікація архітектури — Сервіс прокату самокатів (Component Diagram)

## Мета та межі системи
Проєктую компонентну архітектуру сервісу прокату електросамокатів (клієнтський застосунок + бекенд + база даних), яка інтегрує попередні моделі:
- **Дані (Завдання 1)**: 4 таблиці (`USER`, `STATION`, `SCOOTER`, `RENTAL`) у репозиторії [KPIlabs](https://github.com/DmytroYevmenenko/KPIlabs).
- **Вимоги та прецеденти (Завдання 2)**: `FR-01`–`FR-08`, `NFR-01`–`NFR-06` (до 400 активних поїздок, `p95 <= 1.0 с`, `TLS 1.3`, `Chrome 120+` / `Safari iOS 16+`) та `UC-1`–`UC-5`.
- **Взаємодія та процес (Завдання 3–4)**: послідовність завершення поїздки `UC-3`, асинхронний вебхук оплати `UC-4`, перевірка `capacity`, пошук іншої вільної станції, зупинка при `battery_level = 0%` і повторне списання при помилці оплати.

**Межа системи (`Scooter Rental System`)** охоплює клієнтський застосунок, API Gateway, 3 доменні сервіси бекенду, шар доступу до даних (`Data Access Layer`) та базу даних. **Зовнішніми інтеграціями** поза межею системи є `Payment Gateway` (платіжний шлюз, який веде статус транзакції за `RENTAL.id`) та `Map & Geolocation API`.

## Компоненти системи
1. **Web / Mobile Client (`UI`)**: Інтерфейс українською мовою для `Chrome 120+` та `Safari iOS 16+` (`NFR-06`). Відображає станції на мапі (`UC-1`), таймер активної поїздки (`FR-06`), завершення оренди (`UC-3`) та історію (`UC-5`).
2. **API Gateway**: Єдина точка входу по `TLS 1.3` (`NFR-04`), перевіряє авторизацію `USER`, обмежує навантаження до 400 активних поїздок із поверненням коду `429` (`NFR-02`), маршрутизує REST-запити клієнта та приймає вхідні вебхуки платіжного шлюзу (`UC-4`).
3. **Rental Service**: Ядро бізнес-логіки оренди. Виконує старт поїздки (`FR-02`: `battery_level > 10%`, створення `RENTAL`), контроль тривалості та автозупинку при `battery_level = 0%` (`FR-06`, `FR-07`), перевірку `capacity` через `Station & Scooter Service` і фіксацію `end_time`, `total_cost` та `SCOOTER.station_id` (`FR-03`–`FR-05`).
4. **Station & Scooter Service**: Керує даними станцій (`STATION`), доступними самокатами (`SCOOTER`), зарядом (`battery_level`) та пошуком найближчої вільної станції, якщо обрана заповнена (`FR-01`, `FR-04`).
5. **Billing & Payment Service**: Рахує вартість поїздки (`total_cost`), ініціює списання у `Payment Gateway` за `RENTAL.id`, обробляє вхідний вебхук статусу оплати (`UC-4`) та виконує повторні списання при відмові банку (`FR-05`).
6. **Data Access Layer (`Repository`)**: Інкапсулює SQL-запити й локальні транзакції над сутностями `USER`, `STATION`, `SCOOTER`, `RENTAL` із забезпеченням точності UTC `±1 с` (`NFR-03`).
7. **PostgreSQL Database (`DB`)**: Реляційне сховище з 4 таблиць Завдання 1 (`USER`, `STATION`, `SCOOTER`, `RENTAL`).

## Provided та Required інтерфейси
- `API Gateway` **надає (provided)** `IRentalRestAPI` для `UI` та `IPaymentWebhookAPI` для зовнішнього `Payment Gateway`; **вимагає (required)** `IRentalCore`, `IStationQuery`, `IBillingControl`.
- `Rental Service` **надає** `IRentalCore`; **вимагає** `IStationQuery`, `IBillingControl` та `IRentalRepo`.
- `Station & Scooter Service` **надає** `IStationQuery`; **вимагає** `IStationRepo` та зовнішній `IMapTilesAPI`.
- `Billing & Payment Service` **надає** `IBillingControl`; **вимагає** `IRentalRepo` та зовнішній `IPaymentGatewayAPI`.
- `Data Access Layer` **надає** `IRentalRepo` та `IStationRepo`; **вимагає** `ISqlConnection` від `PostgreSQL DB`.

## Критерії прийняття
- Чітко позначена межа системи (`Scooter Rental System`), яка відокремлює внутрішні компоненти від зовнішніх інтеграцій (`Payment Gateway`, `Map & Geolocation API`).
- Визначені `provided`- та `required`-інтерфейси між усіма рівнями (`UI → API Gateway → Domain Services → Data Access Layer → DB`).
- Кожен компонент і залежність протрасовані до сутностей Завдання 1, вимог Завдання 2 і сценаріїв Завдань 3–4.