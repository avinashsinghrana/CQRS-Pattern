package com.example.cqrs.command.dto;
import lombok.Data;
@Data
public class CreateProductCommand {
    private String id;
    private String name;
    private double price;
    private int stock;
}
