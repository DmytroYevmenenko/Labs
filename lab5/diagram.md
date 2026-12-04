# Component Diagram — Сервіс прокату електросамокатів

```mermaid
flowchart LR
    subgraph External ["External Integrations"]
        PayGW["«external»<br/>Payment Gateway"]
        MapExt["«external»<br/>Map & Geolocation API"]
    end

    subgraph System ["Scooter Rental System (System Boundary)"]
        UI["«component»<br/>Web / Mobile UI"]
        IRest(["IRentalRestAPI"])
        Gateway["«component»<br/>API Gateway"]

        IRental(["IRentalCore"])
        IStation(["IStationQuery"])

        RentalSvc["«component»<br/>Rental Service"]
        StationSvc["«component»<br/>Station & Scooter Service"]

        ISql(["ISqlConnection"])
        DB[("«database»<br/>PostgreSQL DB<br/>USER, STATION, SCOOTER, RENTAL")]
    end

    IPayExt(["IPaymentGatewayAPI"])
    IMapExt(["IMapTilesAPI"])

    UI -- "required" --- IRest
    IRest --- Gateway

    Gateway -- "required" --- IRental
    IRental --- RentalSvc

    Gateway -- "required" --- IStation
    IStation --- StationSvc

    RentalSvc -- "required" --- IStation
    RentalSvc -- "required" --- IPayExt
    IPayExt --- PayGW

    StationSvc -- "required" --- IMapExt
    IMapExt --- MapExt

    RentalSvc -- "required" --- ISql
    StationSvc -- "required" --- ISql
    ISql --- DB
```