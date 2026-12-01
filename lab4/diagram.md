# Activity Diagram — UC-3 «Завершення поїздки та розрахунок вартості»

```mermaid
flowchart TD
    startNode([Початок: активна поїздка RENTAL.end_time IS NULL]) --> forkNode[FORK: паралельний контроль поїздки]

    forkNode --> telemetryBranch
    forkNode --> userBranch

    subgraph telemetryBranch [Гілка моніторингу телеметрії]
        tReceive[ScooterTelemetry надсилає повідомлення reportTelemetry] --> tCheck{battery_level == 0 і end_time == NULL?}
        tCheck -- Ні --> tContinue[Оновити рівень заряду та продовжити моніторинг]
        tContinue --> tReceive
        tCheck -- Так --> tStop[RentalService: закрити поїздку без станції, SCOOTER.station_id = NULL]
        tStop --> tBill[BillingService: розрахувати total_cost та надіслати запит PaymentGateway]
        tBill --> tNotify[Надіслати користувачу повідомлення notifyEmergencyBatteryStop]
    end

    subgraph userBranch [Гілка завершення поїздки користувачем]
        uStart[Користувач надсилає finishRide] --> uSlot{Атомарна перевірка: є вільне місце на станції?}
        uSlot -- Ні --> uFull[Залишити end_time = NULL, підібрати найближчі станції]
        uFull --> uAltMsg[Надіслати UI повідомлення stationFullError]
        uAltMsg --> uStart
        uSlot -- Так --> uClose[Прив'язати SCOOTER.station_id, записати end_time і total_cost]
        uClose --> uCharge[BillingService надсилає запит chargeUser до PaymentGateway]
        uCharge --> uResp{Відповідь PaymentGateway?}
        uResp -- Схвалено --> uOk[Повідомити UI: rideCompleted]
        uResp -- Відхилено --> uErr[Повідомити UI: showPaymentErrorAndRetryButton]
        uErr --> uRetry{Користувач повторює оплату?}
        uRetry -- Так --> uCharge
        uRetry -- Ні --> uEndFail([Завершення гілки з несплаченим боргом])
    end

    uOk --> webhookWait[Очікування асинхронного повідомлення paymentWebhook від PaymentGateway]
    webhookWait --> whCheck{Статус вебхука?}
    whCheck -- SUCCEEDED --> whOk[BillingService: confirmPaymentReceipt]
    whCheck -- FAILED --> whFail[BillingService: flagPaymentFailureForRetry]
    whOk --> endProcess([Кінець процесу])
    whFail --> endProcess
```