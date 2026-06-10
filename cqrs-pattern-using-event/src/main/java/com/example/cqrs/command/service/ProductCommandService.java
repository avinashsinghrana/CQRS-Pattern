package com.example.cqrs.command.service;
import com.example.cqrs.command.dto.CreateProductCommand;
import com.example.cqrs.command.entity.ProductWriteEntity;
import com.example.cqrs.command.events.ProductCreatedEvent;
import com.example.cqrs.command.repository.ProductCommandRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;

@Service
public class ProductCommandService {

    @Autowired
    private ProductCommandRepository repository;

    @Autowired
    private ApplicationEventPublisher eventPublisher;

    public String createProduct(CreateProductCommand command) {
        // Business logic validation could go here
        
        ProductWriteEntity entity = new ProductWriteEntity(
            command.getId(), command.getName(), command.getPrice(), command.getStock()
        );
        repository.save(entity);

        // Publish event to notify Query side
        ProductCreatedEvent event = new ProductCreatedEvent(
            command.getId(), command.getName(), command.getPrice(), command.getStock()
        );
        eventPublisher.publishEvent(event);

        return "Product created successfully: " + command.getId();
    }
}
