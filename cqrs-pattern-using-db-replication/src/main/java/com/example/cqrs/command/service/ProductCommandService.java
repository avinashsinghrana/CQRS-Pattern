package com.example.cqrs.command.service;
import com.example.cqrs.command.dto.CreateProductCommand;
import com.example.cqrs.domain.entity.Product;
import com.example.cqrs.command.repository.ProductCommandRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class ProductCommandService {

    @Autowired
    private ProductCommandRepository repository;

    public String createProduct(CreateProductCommand command) {
        Product entity = new Product(
            command.getId(), command.getName(), command.getPrice(), command.getStock()
        );
        repository.save(entity);
        return "Product created successfully in primary database: " + command.getId();
    }
}
