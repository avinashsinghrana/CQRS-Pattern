package com.example.cqrs.query.repository;
import com.example.cqrs.domain.entity.Product;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ProductQueryRepository extends JpaRepository<Product, String> {}
