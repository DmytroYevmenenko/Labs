# Activity Diagram — UC-3 «Завершення поїздки та розрахунок вартості»

```mermaid
flowchart TD
    startNode([Початок: активна поїздка RENTAL.end_time IS NULL]) --> forkNode[FORK: паралельний контроль поїздки]

    forkNode --> telemetryBranch
    forkNode --> userBranch

    subgraph telemetryBranch [Гілка моніторингу телеметрії]
        tReceive[ScooterTelemetry надсилає повідомлення reportTelemetry] --> tAlreadyClosed{Поїздку вже закрито користувачем end_time != NULL?}
        tAlreadyClosed -- Так --> tMerge[MERGE: гілка телеметрії завершена]
        tAlreadyClosed -- Ні --> tCheck{battery_level == 0?}
        tCheck -- Ні --> tContinue[Оновити рівень заряду та продовжити моніторинг]
        tContinue --> tReceive
        tCheck -- Так --> tStop[RentalService: закрити поїздку без станції, SCOOTER.station_id = NULL]
        tStop --> tBill[BillingService: розрахувати total_cost та надіслати запит PaymentGateway]
        tBill --> tNotify[Надіслати користувачу повідомлення notifyEmergencyBatteryStop]
        tNotify --> tMerge
    end

    subgraph userBranch [Гілка завершення поїздки користувачем]
        uStart[Користувач надсилає finishRide] --> uAlreadyClosed{Поїздку вже закрито по 0% батареї?}
        uAlreadyClosed -- Так --> uMerge[MERGE: гілка користувача завершена]
        uAlreadyClosed -- Ні --> uSlot{Атомарна перевірка: є вільне місце на станції?}
        uSlot -- Ні --> uFull[Залишити end_time = NULL, підібрати найближчі станції]
        uFull --> uAltMsg[Надіслати UI повідомлення stationFullError]
        uAltMsg --> uStart
        uSlot -- Так --> uClose[Прив'язати SCOOTER.station_id, записати end_time і total_cost]
        uClose --> uCharge[BillingService надсилає запит chargeUser за збереженим total_cost]
        uCharge --> uResp{Відповідь PaymentGateway отримана вчасно?}
        uResp -- Таймаут шлюзу --> uTimeout[Зафіксувати очікування асинхронного вебхука без блокування]
        uTimeout --> uMerge
        uResp -- Схвалено --> uOk[Повідомити UI: rideCompleted]
        uOk --> uMerge
        uResp -- Відхилено --> uErr[Повідомити UI: showPaymentErrorAndRetryButton]
        uErr --> uRetry{Користувач повторює оплату в межах вікна спроби?}
        uRetry -- Так --> uCharge
        uRetry -- Ні / Час очікування вичерпано --> uMerge
    end

    tMerge --> joinNode[JOIN: дочекатися завершення обох паралельних гілок]
    uMerge --> joinNode

    joinNode --> endProcess([Кінець основного процесу])

    endProcess -. Може надійти асинхронно пізніше .-> webhookHandler

    subgraph webhookHandler [Зовнішня подія: асинхронний вебхук від PaymentGateway]
        whReceive[PaymentGateway надсилає повідомлення paymentWebhook] --> whCheck{Статус платежу у вебхуку?}
        whCheck -- SUCCEEDED --> whOk[BillingService: confirmPaymentReceipt]
        whCheck -- FAILED --> whFail[BillingService: flagPaymentFailureForRetry]
        whOk --> whEnd([Обробку вебхука завершено])
        whFail --> whEnd
    end
```