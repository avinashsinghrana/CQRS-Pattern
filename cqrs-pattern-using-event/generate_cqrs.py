import os

base_dir = "/Users/avinashrana/.gemini/antigravity/scratch/cqrs-pattern-demo"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

# POM File
pom_content = """<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.2.3</version>
        <relativePath/>
    </parent>
    <groupId>com.example.cqrs</groupId>
    <artifactId>cqrs-demo</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    
    <properties>
        <java.version>17</java.version>
    </properties>
    
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        <dependency>
            <groupId>com.mysql</groupId>
            <artifactId>mysql-connector-j</artifactId>
            <scope>runtime</scope>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <optional>true</optional>
        </dependency>
    </dependencies>
</project>
"""
write_file(os.path.join(base_dir, "pom.xml"), pom_content)

# Application Properties
props_content = """spring.datasource.url=jdbc:mysql://localhost:3306/microservice
spring.datasource.username=root
spring.datasource.password=credable
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.properties.hibernate.dialect=org.hibernate.dialect.MySQLDialect
server.port=8085
"""
write_file(os.path.join(base_dir, "src/main/resources/application.properties"), props_content)

# Main Application
main_pkg = "com/example/cqrs"
java_path = os.path.join(base_dir, "src/main/java", main_pkg)

write_file(f"{java_path}/CqrsApplication.java", """package com.example.cqrs;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableAsync;

@SpringBootApplication
@EnableAsync
public class CqrsApplication {
    public static void main(String[] args) {
        SpringApplication.run(CqrsApplication.class, args);
    }
}
""")

# ---------- COMMAND SIDE ----------
write_file(f"{java_path}/command/entity/ProductWriteEntity.java", """package com.example.cqrs.command.entity;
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
""")

write_file(f"{java_path}/command/repository/ProductCommandRepository.java", """package com.example.cqrs.command.repository;
import com.example.cqrs.command.entity.ProductWriteEntity;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ProductCommandRepository extends JpaRepository<ProductWriteEntity, String> {}
""")

write_file(f"{java_path}/command/dto/CreateProductCommand.java", """package com.example.cqrs.command.dto;
import lombok.Data;
@Data
public class CreateProductCommand {
    private String id;
    private String name;
    private double price;
    private int stock;
}
""")

write_file(f"{java_path}/command/events/ProductCreatedEvent.java", """package com.example.cqrs.command.events;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class ProductCreatedEvent {
    private String id;
    private String name;
    private double price;
    private int stock;
}
""")

write_file(f"{java_path}/command/service/ProductCommandService.java", """package com.example.cqrs.command.service;
import com.example.cqrs.command.dto.CreateProductCommand;
import com.example.cqrs.command.entity.ProductWriteEntity;
import com.example.cqrs.command.events.ProductCreatedEvent;
import com.example.cqrs.command.repository.ProductCommandRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;

@Service
public class ProductCommandService {

    @Autowired
    private ProductCommandRepository repository;

    @Autowired
    private ApplicationEventPublisher eventPublisher;

    public String createProduct(CreateProductCommand command) {
        // Business logic validation could go here
        
        ProductWriteEntity entity = new ProductWriteEntity(
            command.getId(), command.getName(), command.getPrice(), command.getStock()
        );
        repository.save(entity);

        // Publish event to notify Query side
        ProductCreatedEvent event = new ProductCreatedEvent(
            command.getId(), command.getName(), command.getPrice(), command.getStock()
        );
        eventPublisher.publishEvent(event);

        return "Product created successfully: " + command.getId();
    }
}
""")

write_file(f"{java_path}/command/controller/ProductCommandController.java", """package com.example.cqrs.command.controller;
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
""")


# ---------- QUERY SIDE ----------
write_file(f"{java_path}/query/entity/ProductReadEntity.java", """package com.example.cqrs.query.entity;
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
""")

write_file(f"{java_path}/query/repository/ProductQueryRepository.java", """package com.example.cqrs.query.repository;
import com.example.cqrs.query.entity.ProductReadEntity;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ProductQueryRepository extends JpaRepository<ProductReadEntity, String> {}
""")

write_file(f"{java_path}/query/projector/ProductEventProjector.java", """package com.example.cqrs.query.projector;
import com.example.cqrs.command.events.ProductCreatedEvent;
import com.example.cqrs.query.entity.ProductReadEntity;
import com.example.cqrs.query.repository.ProductQueryRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.event.EventListener;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Component;

@Component
public class ProductEventProjector {

    @Autowired
    private ProductQueryRepository repository;

    @EventListener
    @Async
    public void on(ProductCreatedEvent event) {
        String displayStatus = event.getStock() > 0 ? "IN_STOCK" : "OUT_OF_STOCK";
        
        ProductReadEntity entity = new ProductReadEntity(
            event.getId(),
            event.getName(),
            event.getPrice(),
            event.getStock(),
            displayStatus
        );
        repository.save(entity);
        System.out.println("Query Model Updated for Product: " + event.getId());
    }
}
""")

write_file(f"{java_path}/query/controller/ProductQueryController.java", """package com.example.cqrs.query.controller;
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
""")

print("Generated CQRS Spring Boot Project")
