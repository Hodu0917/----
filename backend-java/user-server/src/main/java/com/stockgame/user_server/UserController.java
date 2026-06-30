package com.stockgame.user_server;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/users")
public class UserController {

    @Autowired
    private UserRepository userRepository;

    // 유저 생성 (초기 자본금 10만 원 자동 지급)
    @PostMapping("/create")
    public User createUser(@RequestParam String username) {
        User newUser = new User();
        newUser.setUsername(username);
        return userRepository.save(newUser); 
    }

    // 전체 유저 목록 조회
    @GetMapping
    public List<User> getAllUsers() {
        return userRepository.findAll();
    }
}
