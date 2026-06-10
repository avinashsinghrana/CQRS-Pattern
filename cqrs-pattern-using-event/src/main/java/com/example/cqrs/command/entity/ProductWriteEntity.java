package com.example.cqrs.command.entity;
import jakarta.persistence.*;
import lombok.*;

@Entity
@Table(name = "product_write_model")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class ProductWriteEntity {
    @Id
    private String id;
    private String name;
    private double price;
    private int stock;
}
