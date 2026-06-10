package com.example.cqrs.query.repository;
import com.example.cqrs.query.entity.ProductReadEntity;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ProductQueryRepository extends JpaRepository<ProductReadEntity, String> {}
