package com.stockgame.user_server;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.List;

public interface UserStockRepository extends JpaRepository<UserStock, Long> {
    Optional<UserStock> findByUserIdAndStockCode(Long userId, String stockCode);
    
    // 💡 유저 ID로 보유한 모든 주식 리스트를 찾아오는 메서드 선언 추가!
    List<UserStock> findAllByUserId(Long userId);
}
