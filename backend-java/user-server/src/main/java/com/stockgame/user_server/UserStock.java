package com.stockgame.user_server;

import jakarta.persistence.*;

@Entity
@Table(name = "user_stocks")
public class UserStock {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private Long userId; // 누구의 주식인지
    private String stockCode; // 주식 종목 코드 (예: AAPL, 삼성전자)
    private int quantity; // 보유 수량
    private int averagePrice; // 평단가 (평균 매수 가격)

    // Getter & Setter
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    
    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }
    
    public String getStockCode() { return stockCode; }
    public void setStockCode(String stockCode) { this.stockCode = stockCode; }
    
    public int getQuantity() { return quantity; }
    public void setQuantity(int quantity) { this.quantity = quantity; }
    
    public int getAveragePrice() { return averagePrice; }
    public void setAveragePrice(int averagePrice) { this.averagePrice = averagePrice; }
}
