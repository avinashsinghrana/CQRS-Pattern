package com.example.cqrs.command.controller;
import com.example.cqrs.command.dto.CreateProductCommand;
import com.example.cqrs.command.service.ProductCommandService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/commands/products")
public class ProductCommandController {

    @Autowired
    private ProductCommandService service;

    @PostMapping
    public ResponseEntity<String> createProduct(@RequestBody CreateProductCommand command) {
        String result = service.createProduct(command);
        return ResponseEntity.ok(result);
    }
}
