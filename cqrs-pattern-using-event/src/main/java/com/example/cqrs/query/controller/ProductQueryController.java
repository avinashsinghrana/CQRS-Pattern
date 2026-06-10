package com.example.cqrs.query.controller;
import com.example.cqrs.query.entity.ProductReadEntity;
import com.example.cqrs.query.repository.ProductQueryRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/queries/products")
public class ProductQueryController {

    @Autowired
    private ProductQueryRepository repository;

    @GetMapping
    public ResponseEntity<List<ProductReadEntity>> getAllProducts() {
        return ResponseEntity.ok(repository.findAll());
    }

    @GetMapping("/{id}")
    public ResponseEntity<ProductReadEntity> getProduct(@PathVariable String id) {
        var product = repository.findById(id);
        return product.map(ResponseEntity::ok)
                      .orElseGet(() -> ResponseEntity.notFound().build());
    }
}
