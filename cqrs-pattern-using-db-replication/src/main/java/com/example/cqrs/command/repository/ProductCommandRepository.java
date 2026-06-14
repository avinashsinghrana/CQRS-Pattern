package com.example.cqrs.command.repository;
import com.example.cqrs.domain.entity.Product;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ProductCommandRepository extends JpaRepository<Product, String> {}
