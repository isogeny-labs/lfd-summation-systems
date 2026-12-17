CXXFLAGS ?= -O3 -std=c++17
cap: cap.cpp
	$(CXX) $(CXXFLAGS) $(CPPFLAGS) $< $(LDFLAGS) -lm4ri -o $@
.PHONY: test
test: cap
	python3 -m unittest -v
