# Component Diagram — Сервіс прокату електросамокатів

```mermaid
flowchart LR
    subgraph External ["External Integrations"]
        direction TB
        PayGW["«external»<br/>Payment Gateway"]
        MapExt["«external»<br/>Map & Geolocation API"]
    end

    subgraph System ["Scooter Rental System (System Boundary)"]
        direction LR

        UI["«component»<br/>Web / Mobile UI<br/>(Chrome 120+, Safari iOS 16+)"]

        IRest(["IRentalRestAPI"])
        IWebhook(["IPaymentWebhookAPI"])

        Gateway["«component»<br/>API Gateway<br/>(TLS 1.3 / Rate Limit 429)"]

        IRental(["IRentalCore"])
        IStation(["IStationQuery"])
        IBilling(["IBillingControl"])

        RentalSvc["«component»<br/>Rental Service"]
        StationSvc["«component»<br/>Station & Scooter Service"]
        BillingSvc["«component»<br/>Billing & Payment Service"]

        IRentalRepo(["IRentalRepo"])
        IStationRepo(["IStationRepo"])

        DAL["«component»<br/>Data Access Layer"]
        ISql(["ISqlConnection"])
        DB[("«database»<br/>PostgreSQL DB<br/>USER, STATION, SCOOTER, RENTAL")]
    end

    IPayExt(["IPaymentGatewayAPI"])
    IMapExt(["IMapTilesAPI"])

    %% UI <-> API Gateway
    UI -- "required" --- IRest
    IRest --- Gateway

    %% External Webhook -> API Gateway
    PayGW -. "async webhook (UC-4)" .-> IWebhook
    IWebhook --- Gateway

    %% API Gateway -> Domain Services
    Gateway -- "required" --- IRental
    IRental --- RentalSvc

    Gateway -- "required" --- IStation
    IStation --- StationSvc

    Gateway -- "required" --- IBilling
    IBilling --- BillingSvc

    %% Inter-service dependencies
    RentalSvc -- "required" --- IStation
    RentalSvc -- "required" --- IBilling

    %% Domain Services -> Data Access Layer
    RentalSvc -- "required" --- IRentalRepo
    IRentalRepo --- DAL

    StationSvc -- "required" --- IStationRepo
    IStationRepo --- DAL

    BillingSvc -- "required" --- IRentalRepo

    %% Data Access Layer -> DB
    DAL -- "required" --- ISql
    ISql --- DB

    %% Domain Services -> External Integrations
    StationSvc -- "required" --- IMapExt
    IMapExt --- MapExt

    BillingSvc -- "required" --- IPayExt
    IPayExt --- PayGW
```