package com.example.cqrs.query.entity;
import jakarta.persistence.*;
import lombok.*;

@Entity
@Table(name = "product_read_model")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class ProductReadEntity {
    @Id
    private String id;
    private String name;
    private double price;
    private int stock;
    private String displayStatus; // Pre-calculated field for fast reads
}
