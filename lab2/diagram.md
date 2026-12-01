### Use Case діаграма — Сервіс прокату самокатів

```mermaid
classDiagram
    direction LR

    class Guest {
        <<actor>>
    }
    class User {
        <<actor>>
    }
    class PaymentGateway {
        <<actor>>
    }

    User --|> Guest : успадковує

    namespace Сервіс_прокату_самокатів {
        class UC1["UC-1: Перегляд станцій та самокатів"] {
            <<usecase>>
        }
        class UC2["UC-2: Початок оренди самоката"] {
            <<usecase>>
        }
        class UC3["UC-3: Завершення поїздки та розрахунок вартості"] {
            <<usecase>>
        }
        class UC4["UC-4: Надсилання вебхуку статусу оплати"] {
            <<usecase>>
        }
        class UC5["UC-5: Перегляд історії поїздок"] {
            <<usecase>>
        }
    }

    Guest -- UC1
    User -- UC2
    User -- UC3
    User -- UC5
    PaymentGateway -- UC4

    UC2 ..> UC1 : <<include>>
    UC4 ..> UC3 : <<extend>>