package com.example.cqrs.query.projector;
import com.example.cqrs.command.events.ProductCreatedEvent;
import com.example.cqrs.query.entity.ProductReadEntity;
import com.example.cqrs.query.repository.ProductQueryRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.event.EventListener;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Component;

@Component
public class ProductEventProjector {

    @Autowired
    private ProductQueryRepository repository;

    @EventListener
    @Async
    public void on(ProductCreatedEvent event) {
        String displayStatus = event.getStock() > 0 ? "IN_STOCK" : "OUT_OF_STOCK";
        
        ProductReadEntity entity = new ProductReadEntity(
            event.getId(),
            event.getName(),
            event.getPrice(),
            event.getStock(),
            displayStatus
        );
        repository.save(entity);
        System.out.println("Query Model Updated for Product: " + event.getId());
    }
}
