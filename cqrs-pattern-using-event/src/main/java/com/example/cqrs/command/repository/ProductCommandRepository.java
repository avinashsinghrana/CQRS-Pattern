package com.example.cqrs.command.repository;
import com.example.cqrs.command.entity.ProductWriteEntity;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ProductCommandRepository extends JpaRepository<ProductWriteEntity, String> {}
